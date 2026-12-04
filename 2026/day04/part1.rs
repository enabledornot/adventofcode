use std::fs::File;
use std::io::{BufRead, BufReader};
use std::collections::HashSet;

fn main() -> Result<(), std::io::Error>{
    let file = File::open("input.txt")?;
    let read = BufReader::new(file);
    let mut dist = 0;
    for str in read.lines() {
        let st = str?;
        let mut ranges: HashSet<usize> = (1..=st.len()).collect();
        let mut prev: Vec<char> = Vec::new();
        for (i, c) in st.chars().enumerate() {
            if c != '?' {
                for x in ranges.iter().copied().collect::<Vec<_>>() {
                    let mut pos = i % x as usize;
                    while pos < prev.len() {
                        if  prev[pos] != '?' && prev[pos] != c {
                            ranges.remove(&x);
                            break;
                        }
                        pos += x as usize;
                    }
                }
            }
            prev.push(c);
        }
        let min = ranges.iter().min().unwrap();
        dist += ranges.iter().min().unwrap();
        println!("{}  {}",st, min);
    }
    println!("The answer to Part 1 is: {}",dist);
    Ok(())
}