fun divisaoLonga(A: String, B: Int): Int {
    var resto = 0
    for (c in A) {
        resto = (resto * 10 + c.toString().toInt()) % B
    }
    return resto
}

fun main() {
    val A = readLine()!!
    val B = readLine()!!.toInt()

    val resto = divisaoLonga(A, B)

    println(resto)
}
/*runtime error */