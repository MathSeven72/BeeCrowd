def divisao_longa(A, B)
    resto = 0
    A.each_char do |c|
      digit = c.to_i
      resto = (resto * 10 + digit) % B
    end
    resto
  end
  
  A = gets.chomp
  B = gets.chomp.to_i
  
  resto = divisao_longa(A, B)
  
  puts resto

#runtime error