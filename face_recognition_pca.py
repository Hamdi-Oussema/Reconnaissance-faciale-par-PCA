import cv2
import os
import numpy as np


class FaceRecognitionPCA:

    def __init__(self, n_components=30):

        self.n_components = n_components

        self.face_cascade = cv2.CascadeClassifier(
            cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
        )

        self.mean = None
        self.eigenvectors = None
        self.projections = []
        self.labels = []

    def detect_face(self, image):

        if image is None:
            return None, None

        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

        faces = self.face_cascade.detectMultiScale(
            gray,
            scaleFactor=1.3,
            minNeighbors=5
        )

        if len(faces) == 0:
            return None, None

        faces = sorted(faces, key=lambda x: x[2] * x[3], reverse=True)

        (x, y, w, h) = faces[0]

        face = gray[y:y + h, x:x + w]

        face = cv2.resize(face, (100, 100))

        return face, (x, y, w, h)

    def load_dataset(self, dataset_path):

        X = []
        y = []

        for person in os.listdir(dataset_path):

            person_folder = os.path.join(dataset_path, person)

            if not os.path.isdir(person_folder):
                continue

            for image_name in os.listdir(person_folder):

                img_path = os.path.join(person_folder, image_name)

                image = cv2.imread(img_path)

                face, _ = self.detect_face(image)

                if face is not None:
                    face_vector = face.flatten()

                    X.append(face_vector)
                    y.append(person)

        return np.array(X), y

    def compute_pca(self, X):

        self.mean = np.mean(X, axis=0)

        X_centered = X - self.mean

        cov_matrix = np.cov(X_centered, rowvar=False)

        eigenvalues, eigenvectors = np.linalg.eigh(cov_matrix)

        idx = np.argsort(eigenvalues)[::-1]

        eigenvectors = eigenvectors[:, idx]

        self.eigenvectors = eigenvectors[:, :self.n_components]

        self.projections = []

        for i in range(len(X)):

            projection = np.dot(X_centered[i], self.eigenvectors)

            self.projections.append(projection)

    def project(self, face_vector):

        face_centered = face_vector - self.mean

        projection = np.dot(face_centered, self.eigenvectors)

        return projection

    def recognize(self, image_path, threshold=3000):

        image = cv2.imread(image_path)

        face, rect = self.detect_face(image)

        if face is None:
            return None, None, "No Face", None

        face_vector = face.flatten()

        test_projection = self.project(face_vector)

        min_dist = float("inf")
        label = None

        for i, train_projection in enumerate(self.projections):

            dist = np.linalg.norm(test_projection - train_projection)

            if dist < min_dist:
                min_dist = dist
                label = self.labels[i]

        if min_dist < threshold:
            decision = "Match"
        else:
            decision = "No Match"

        return label, min_dist, decision, rect