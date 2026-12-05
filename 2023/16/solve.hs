import Data.Set (Set)
import qualified Data.Set as S
import Data.Array (Array, (!), listArray, bounds)
import Data.List (transpose)

type Grid = Array (Int, Int) Char

data Direction = North | East | South | West deriving (Show, Eq, Ord)

advanceDir (x, y, North) = (x, y-1, North)
advanceDir (x, y, East) = (x+1, y, East)
advanceDir (x, y, South) = (x, y+1, South)
advanceDir (x, y, West) = (x-1, y, West)

rotateDir North = East
rotateDir East = North
rotateDir South = West
rotateDir West = South

rotateDir' North = West
rotateDir' West = North
rotateDir' South = East
rotateDir' East = South

main :: IO ()
main = do
    input <- buildGrid . lines <$> readFile "input"
    print $ S.size $ traverse1 input (0, 0, East)
    let ((0, 0), (m, n)) = bounds input
    let starts = concat
            [ [(x, 0, South) | x <- [0..m]]
            , [(x, n, North) | x <- [0..m]]
            , [(0, y, East) | y <- [0..n]]
            , [(m, y, West) | y <- [0..n]]
            ]
    print $ maximum $ map (S.size . traverse1 input) starts
    return ()

buildGrid :: [String] -> Grid
buildGrid rows = listArray ((0, 0), (w-1, h-1)) (concat $ transpose rows)
    where
        h = length rows
        w = length (head rows)

traverse1 :: Grid -> (Int, Int, Direction) -> Set (Int, Int)
traverse1 grid = let
    toVisit '.' curr = [advanceDir curr]
    toVisit '-' (x, y, East) = [advanceDir (x, y, East)]
    toVisit '-' (x, y, West) = [advanceDir (x, y, West)]
    toVisit '|' (x, y, North) = [advanceDir (x, y, North)]
    toVisit '|' (x, y, South) = [advanceDir (x, y, South)]
    toVisit '-' (x, y, dir) | dir == North || dir == South = [advanceDir (x, y, East), advanceDir (x, y, West)]
    toVisit '|' (x, y, dir) | dir == East || dir == West = [advanceDir (x, y, North), advanceDir (x, y, South)]
    toVisit '/' (x, y, dir) = [advanceDir (x, y, rotateDir dir)]
    toVisit '\\' (x, y, dir) = [advanceDir (x, y, rotateDir' dir)]

    ((0, 0), (m, n)) = bounds grid

    traverse' grid vis p@(x, y, dir)
        | S.member (x, y, dir) vis || x < 0 || y < 0 || x > m || y > n = vis
        | otherwise = foldr (\c vis' -> traverse' grid vis' c) (S.insert (x, y, dir) vis) $ toVisit (grid ! (x, y)) p
    in S.map (\(x, y, d) -> (x, y)) . traverse' grid S.empty
