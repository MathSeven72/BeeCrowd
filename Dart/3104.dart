int divisaoLonga(String A, int B) {
  int resto = 0;
  for (int i = 0; i < A.length; i++) {
    resto = (resto * 10 + int.parse(A[i])) % B;
  }
  return resto;
}

void main() {
  String A = stdin.readLineSync()!;
  int B = int.parse(stdin.readLineSync()!);

  int resto = divisaoLonga(A, B);

  print(resto);
}
/*erro de compilação*/ 