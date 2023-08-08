use std::io::{self, BufRead};

fn divisao_longa(A: &str, B: u32) -> u32 {
    let mut resto = 0;
    for c in A.chars() {
        let digit = c.to_digit(10).unwrap();
        resto = (resto * 10 + digit) % B;
    }
    resto
}

fn main() {
    let stdin = io::stdin();
    let mut lines = stdin.lock().lines();

    let A = lines.next().unwrap().unwrap();
    let B = lines.next().unwrap().unwrap().parse().unwrap();

    let resto = divisao_longa(&A, B);

    println!("{}", resto);
}
/*aceitou*/