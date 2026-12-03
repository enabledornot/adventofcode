use std::fs::File;
use std::io::{BufRead, BufReader};

fn main() -> Result<(), std::io::Error>{
    let file = File::open("input.txt")?;
    let read = BufReader::new(file);
    let mut map: Vec<Vec<bool>> = vec![];
    for str in read.lines() {
        let mut row = Vec::new();
        for c in str?.chars() {
            row.push('#' == c);
        }
        map.push(row);
    }
    let mut count = 0;
    println!("{:?}",map);
    for (i, line) in map.iter().enumerate() {
        for (ii, c) in line.iter().enumerate() {
            if *c {
                let mut pairx = Vec::new();
                let mut pairy = Vec::new();
                for j in 0..map.len() {
                    if map[j][ii] && j != i{
                        pairx.push(j);
                    }
                }
                for k in 0..line.len() {
                    if map[i][k]  && k != ii{
                        pairy.push(k);
                    }
                }
                for x in pairx {
                    for y in &pairy {
                        if map[x][*y] && (i as i32 -x as i32).abs() == (ii as i32-*y as i32).abs() {
                            count += 1
                        }
                    }
                }
            }
        }
    }
    println!("{}", count/4);
    Ok(())
}