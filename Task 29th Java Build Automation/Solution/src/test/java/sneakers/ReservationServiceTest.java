package sneakers;

import org.junit.jupiter.api.Test;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertFalse;
import static org.junit.jupiter.api.Assertions.assertThrows;
import static org.junit.jupiter.api.Assertions.assertTrue;

class ReservationServiceTest {
    private final ReservationService service = new ReservationService();

    @Test
    void recognizesStatusByContent() {
        assertTrue(service.isReserved(String.join("", "RE", "SERVED")));
        assertFalse(service.isReserved("CANCELLED"));
    }

    @Test
    void readsValidSize() {
        assertEquals(42, service.readSize("42"));
    }

    @Test
    void rejectsNonNumericSize() {
        assertThrows(IllegalArgumentException.class, () -> service.readSize("invalid"));
    }
}
