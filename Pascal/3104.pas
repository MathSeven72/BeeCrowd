program DivisaoLonga;

function DivisaoLonga(A: string; B: integer): integer;
var
  i: integer;
  resto: integer;
begin
  resto := 0;
  for i := 1 to Length(A) do
  begin
    resto := (resto * 10 + StrToInt(A[i])) mod B;
  end;
  DivisaoLonga := resto;
end;

var
  A: string;
  B: integer;
  resto: integer;
begin
  ReadLn(A);
  ReadLn(B);
  resto := DivisaoLonga(A, B);
  WriteLn(resto);
end.

#compilation error
