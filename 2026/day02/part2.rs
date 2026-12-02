use std::fs::File;
use std::io::{BufRead, BufReader};

fn main() -> Result<(), std::io::Error>{
    let file = File::open("input.txt")?;
    let read = BufReader::new(file);
    let mut sum = 0;
    let mut cid = 0;
    let mut dist = 0;
    for str in read.lines() {
        let r = (str?.len() - 5)*6 + (5*5);
        println!("{}",r);
    }
    println!("The answer to Part 2 is: {}",dist);
    Ok(())
}