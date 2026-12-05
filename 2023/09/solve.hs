handleCase :: [Int] -> Int
handleCase xs = if all (==0) xs then 0
                else last xs + handleCase differences
                where differences = zipWith (-) (tail xs) xs

handleCase2 :: [Int] -> Int
handleCase2 xs = if all (==0) xs then 0
                else head xs - handleCase2 differences
                where differences = zipWith (-) (tail xs) xs

main :: IO ()
main = do
    input <- map (map read . words) . lines <$> readFile "input" :: IO [[Int]]
    print $ sum $ map handleCase input
    print $ sum $ map handleCase2 input
    return ()
