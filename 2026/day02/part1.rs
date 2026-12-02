use std::fs::File;
use std::io::{BufRead, BufReader};

fn main() -> Result<(), std::io::Error>{
    let file = File::open("input.txt")?;
    let read = BufReader::new(file);
    let mut sum = 0;
    let mut cid = 0;
    let mut dist = 0;
    for str in read.lines() {
        for c in str?.chars() {
            let id = match c {
                'r' => 0,
                'o' => 1,
                'y' => 2,
                'g' => 3,
                'b' => 4,
                'v' => 5,
                _ => -1
            };
            if id <= cid {
                dist += 6 - (cid - id);
                cid = id;
            }
            else {
                dist += id - cid;
                cid = id;
            }
        }
    }
    println!("The answer to Part 1 is: {}",dist);
    Ok(())
}