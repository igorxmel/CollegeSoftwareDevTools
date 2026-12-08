package sneakers;

public class Sneaker {
    private final String sku;

    public Sneaker(String sku) {
        this.sku = sku;
    }

    @Override
    public boolean equals(Object other) {
        return other instanceof Sneaker sneaker && sku.equals(sneaker.sku);
    }

    @Override
    public int hashCode() {
        return sku.hashCode();
    }
}
