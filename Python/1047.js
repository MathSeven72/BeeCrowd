const readline = require('readline');

const rl = readline.createInterface({
  input: process.stdin,
  output: process.stdout
});

rl.question((input) => {
  const valores = input.split(' ');

  const inicioH = parseInt(valores[0]);
  const inicioM = parseInt(valores[1]);
  const fimH = parseInt(valores[2]);
  const fimM = parseInt(valores[3]);

  let horas = 0;
  let minutos = 0;

  if (inicioH < fimH) {
    horas = Math.abs(inicioH - fimH);

    if (inicioM < fimM) {
      minutos = Math.abs(inicioM - fimM);
    }

    if (inicioM > fimM) {
      horas -= 1;
      minutos = (60 - inicioM) + fimM;
    }

    if (inicioM === fimM) {
      minutos = 0;
    }
  }

  if (inicioH > fimH) {
    horas = (fimH + 24) - inicioH;

    if (inicioM < fimM) {
      minutos = Math.abs(inicioM - fimM);
    }

    if (inicioM > fimM) {
      horas -= 1;
      minutos = (60 - inicioM) + fimM;
    }

    if (inicioM === fimM) {
      minutos = 0;
    }
  }

  if (inicioH === fimH) {
    if (inicioM < fimM) {
      minutos = Math.abs(inicioM - fimM);
      horas = 0;
    }

    if (inicioM > fimM) {
      horas = 23;
      minutos = (60 - inicioM) + fimM;
    }

    if (inicioM === fimM) {
      horas = 24;
      minutos = 0;
    }
  }

  console.log(`O JOGO DUROU ${horas} HORA(S) E ${minutos} MINUTO(S)`);

  rl.close();
});
