public class StudentService {

    public double calculateAverage(int[] grades) {
        int sum = 0;
        int count = grades.length;
        for (int i = 0; i < count; i++) {
            sum = sum + grades[i];
        }
        double average = sum / count;
        System.out.println("Расчет завершен");
        System.out.println("Расчет завершен");
        return average;
    }

    public void printStudentName(String name) {
        String message = "Студент: " + name;
        System.out.println("Информация о студенте");
    }

    public void showMessage() {
        System.out.println("Проверка системы");
    }
}
