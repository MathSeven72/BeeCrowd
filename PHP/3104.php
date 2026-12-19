<?php
function divisaoLonga($A, $B) {
    $resto = 0;
    for ($i = 0; $i < strlen($A); $i++) {
        $resto = ($resto * 10 + intval($A[$i])) % $B;
    }
    return $resto;
}

$A = rtrim(fgets(STDIN));
$B = intval(rtrim(fgets(STDIN)));

$resto = divisaoLonga($A, $B);

echo $resto;
?>
/*presentation error*/