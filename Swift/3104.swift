func divisaoLonga(_ A: String, _ B: Int) -> Int {
    var resto = 0
    for char in A {
        if let digit = Int(String(char)) {
            resto = (resto * 10 + digit) % B
        }
    }
    return resto
}

if let A = readLine(), let B = readLine(), let BInt = Int(B) {
    let resto = divisaoLonga(A, BInt)
    print(resto)
}
/* deu certo