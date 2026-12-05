import Data.Char (ord)
import Data.Array

wordsWhen     :: (Char -> Bool) -> String -> [String]
wordsWhen p s =  case dropWhile p s of
                      "" -> []
                      s' -> w : wordsWhen p s''
                            where (w, s'') = break p s'

hash :: [Char] -> Int
hash cs = let
            xs = map ord cs
            go acc x = (acc + x) * 17 `mod` 256
        in foldl go 0 xs

readStep s = readStep' "" s
readStep' acc ('-':[]) = (acc, Nothing)
readStep' acc ('=':fl) = (acc, (Just $ (read fl :: Int)))
readStep' acc (c:rest) = readStep' (acc++[c]) rest

main :: IO ()
main = do
    input <- wordsWhen (==',') . init <$> readFile "input"
    let steps = map readStep input
    print $ sum $ map hash input
    let array = accumArray accumFunc [] (0, 255) $ map (\(n, fl) -> (hash n, (n, fl))) steps
    print $ sum $ map (\(i, l) -> sum $ map (\(i2, (n, fl)) -> (i+1)*(i2)*fl) $ zip [1..] l) $ assocs array

accumFunc list (n, Nothing) = filter ((/= n) . fst) list
accumFunc list (n, Just fl) = go list
    where
        go ((m, _): xs) | n == m = (m, fl) : xs
        go (x : xs) = x : go xs
        go [] = [(n, fl)]
