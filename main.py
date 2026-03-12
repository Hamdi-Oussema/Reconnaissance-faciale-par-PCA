import cv2
from face_recognition_pca import FaceRecognitionPCA


def draw_result(image_path, rect, label, dist, decision):

    image = cv2.imread(image_path)

    if rect is not None:
        x, y, w, h = rect
        cv2.rectangle(image, (x, y), (x+w, y+h), (0,255,0), 2)

    text = f"{label} | Dist={dist:.2f} | {decision}"

    cv2.putText(image,
                text,
                (10,30),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (0,255,0),
                2)

    cv2.imshow("Face Recognition Result", image)

    cv2.waitKey(0)
    cv2.destroyAllWindows()


def main():

    dataset_path = "dataset"
    test_image = "test_images/test1.jpg"

    model = FaceRecognitionPCA(n_components=30)

    print("Chargement du dataset...")

    X, y = model.load_dataset(dataset_path)

    model.labels = y

    print("Nombre d'images :", len(X))

    print("Calcul PCA...")

    model.compute_pca(X)

    print("Reconnaissance...")

    label, dist, decision, rect = model.recognize(test_image)

    print("\n===== RESULTAT =====")

    print("Distance minimale :", dist)
    print("Identité prédite :", label)
    print("Décision finale :", decision)

    draw_result(test_image, rect, label, dist, decision)


if __name__ == "__main__":
    main()