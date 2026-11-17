package ru.college.calculator;

import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertThrows;

class CalculatorTest {

    private Calculator calculator;

    @BeforeEach
    void setUp() {
        calculator = new Calculator();
    }

    @Test
    void addsTwoNumbers() {
        assertEquals(7.0, calculator.add(3, 4));
    }

    @Test
    void subtractsSecondFromFirst() {
        assertEquals(-1.0, calculator.subtract(3, 4));
    }

    @Test
    void multipliesTwoNumbers() {
        assertEquals(12.0, calculator.multiply(3, 4));
    }

    @Test
    void dividesFirstBySecond() {
        assertEquals(2.5, calculator.divide(5, 2));
    }

    @Test
    void divisionByZeroIsRejected() {
        assertThrows(IllegalArgumentException.class, () -> calculator.divide(5, 0));
    }

    @Test
    void remainderOfDivision() {
        assertEquals(1.0, calculator.remainder(7, 3));
    }
}
