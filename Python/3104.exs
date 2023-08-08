def module do
  def divisao_longa(A, B) do
    A
    |> String.graphemes()
    |> Enum.reduce(0, fn c, resto -> rem(resto * 10 + String.to_integer(c), B) end)
  end

  def main do
    A = IO.gets("") |> String.trim()
    B = IO.gets("") |> String.trim() |> String.to_integer()

    resto = divisao_longa(A, B)

    IO.puts(resto)
  end
end

module.main()
#run time error
