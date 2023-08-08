let divisao_longa a b =
  let rec aux resto = function
    | 0 -> resto
    | _ -> let digit = int_of_char a.[0] - int_of_char '0' in
           let novo_resto = (resto * 10 + digit) mod b in
           aux novo_resto (String.sub a 1 (String.length a - 1))
  in
  aux 0 a

let () =
  let a = read_line () in
  let b = read_int () in
  let resto = divisao_longa a b in
  print_int resto;
  print_newline ()

#compilation error
