import java.util.Scanner;

public class Main {
    public static int divisaoLonga(String A, int B) {
        int resto = 0;
        for (char c : A.toCharArray()) {
            resto = (resto * 10 + Character.getNumericValue(c)) % B;
        }
        return resto;
    }

    public static void main(String[] args) {
        Scanner scanner = new Scanner(System.in);
        String A = scanner.next();
        int B = scanner.nextInt();

        int resto = divisaoLonga(A, B);

        System.out.println(resto);
    }
}
