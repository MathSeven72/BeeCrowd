using System;

class Program
{
    static int DivisaoLonga(string A, int B)
    {
        int resto = 0;
        foreach (char c in A)
        {
            resto = (resto * 10 + int.Parse(c.ToString())) % B;
        }
        return resto;
    }

    static void Main(string[] args)
    {
        string A = Console.ReadLine();
        int B = int.Parse(Console.ReadLine());

        int resto = DivisaoLonga(A, B);

        Console.WriteLine(resto);
    }
}
