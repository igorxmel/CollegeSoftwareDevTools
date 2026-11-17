package ru.college.catalog;

/**
 * One sneaker model of the Dream Sneakers catalog.
 */
public record Product(int id, String title, String category, int price, boolean inStock) {
}
