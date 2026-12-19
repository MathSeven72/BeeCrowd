function divisaoLonga(A, B) {
    let resto = 0;
    for (let i = 0; i < A.length; i++) {
        resto = (resto * 10 + parseInt(A.charAt(i))) % B;
    }
    return resto;
}

const readline = require('readline');
const rl = readline.createInterface({
    input: process.stdin,
    output: process.stdout
});

rl.question('', A => {
    rl.question('', B => {
        const resto = divisaoLonga(A, parseInt(B));
        console.log(resto);
        rl.close();
    });
});
/*ta errado*/