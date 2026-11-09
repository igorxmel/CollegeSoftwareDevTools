public class StudentService {

    private static final int MIN_GRADE = 2;
    private static final int MAX_GRADE = 5;

    public double calculateAverage(int[] grades) {
        if (grades == null || grades.length == 0) {
            throw new IllegalArgumentException(
                    "Массив оценок не должен быть пустым");
        }

        int sum = 0;
        for (int grade : grades) {
            if (grade < MIN_GRADE || grade > MAX_GRADE) {
                throw new IllegalArgumentException(
                        "Оценка должна находиться в диапазоне от "
                                + MIN_GRADE + " до " + MAX_GRADE);
            }
            sum += grade;
        }

        double average = (double) sum / grades.length;
        System.out.println("Расчет завершен");
        return average;
    }

    public void printStudentName(String name) {
        String message = "Студент: " + name;
        System.out.println(message);
    }
}
