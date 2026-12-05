import Data.Array
import Data.List (transpose)

type Grid = Array (Int, Int) Char

main :: IO ()
main = do
    grid <- makeGrid . lines <$> readFile "input.test"
    print grid
    return ()

makeGrid :: [[Char]] -> Grid
makeGrid lines = listArray ((0, 0), (m-1, n-1)) . concat . transpose $ lines
    where
        n = length lines
        m = length $ head lines

bestPath :: Grid -> [(Int, Int)]
