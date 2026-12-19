object Main extends App {
  def divisaoLonga(A: String, B: Int): Int = {
    var resto = 0
    for (c <- A) {
      val digit = c.asDigit
      resto = (resto * 10 + digit) % B
    }
    resto
  }

  val A = scala.io.StdIn.readLine()
  val B = scala.io.StdIn.readInt()

  val resto = divisaoLonga(A, B)

  println(resto)
}
/*deu certo