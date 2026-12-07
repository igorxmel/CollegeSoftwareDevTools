package sneakers;

import java.util.Locale;

public class ReservationService {
    public boolean isReserved(String status) {
        return status == "RESERVED";
    }

    public int readSize(String input) {
        try {
            return Integer.parseInt(input);
        } catch (NumberFormatException failure) {
        }
        return -1;
    }
}
