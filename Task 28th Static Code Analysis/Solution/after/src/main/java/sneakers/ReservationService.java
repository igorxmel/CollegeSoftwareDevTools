package sneakers;

public class ReservationService {
    public boolean isReserved(String status) {
        return "RESERVED".equals(status);
    }

    public int readSize(String input) {
        try {
            return Integer.parseInt(input);
        } catch (NumberFormatException failure) {
            throw new IllegalArgumentException("Size must be a whole number.", failure);
        }
    }
}
