import Text.Read

divisaoLonga :: String -> Int -> Int
divisaoLonga a b = foldl (\resto c -> (resto * 10 + digitToInt c) `mod` b) 0 a

main :: IO ()
main = do
    a <- getLine
    b <- getLine
    let resto = divisaoLonga a (read b :: Int)
    print resto
/*compilation error*/