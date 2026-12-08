import java.nio.charset.StandardCharsets;
import java.nio.file.Path;

public class ReservationSmokeTest {
    public static void main(String[] args) throws Exception {
        if (args.length != 1) {
            throw new IllegalArgumentException("Usage: java ReservationSmokeTest.java <classes>");
        }
        String java = Path.of(System.getProperty("java.home"), "bin", "java").toString();
        Process process = new ProcessBuilder(java, "-cp", args[0], "sneakers.ReservationApp", "42")
                .redirectErrorStream(true)
                .start();

        String output = new String(process.getInputStream().readAllBytes(), StandardCharsets.UTF_8);
        int exitCode = process.waitFor();
        boolean reserved = output.lines().anyMatch(line -> line.equals("Reserved: true"));
        if (exitCode != 0 || !reserved) {
            throw new AssertionError("Expected Reserved: true (exit 0). Actual:" + System.lineSeparator() + output);
        }

        System.out.println("TC-06 PASS: Reserved: true");
    }
}
