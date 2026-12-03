use std::fs::File;
use std::io::{BufRead, BufReader};
use std::collections::HashSet;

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
    // println!("{:?}",map);
    let mut points = HashSet::new();
    for (i, line) in map.iter().enumerate() {
        for (ii, c) in line.iter().enumerate() {
            if *c {
                points.insert((i,ii));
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
    count = count / 4;
    for p0 in &points {
        for p1 in &points {
            if p0.0 < p1.0 && p0.1 < p1.1 {
                // println!("{:?}  {:?}",p0,p1);
                let d0 = p1.0 - p0.0;
                let d1 = p1.1 - p0.1;
                if (p1.1 >= d0) {
                    let p2 = (p1.0 + d1, p1.1 - d0);
                    // println!("{:?}",p2);
                    if (p0.1 >= d0) {
                        let p3 = (p0.0 + d1, p0.1 - d0);
                        // println!("--{:?} {:?}",p2,p3);
                        if points.contains(&p2) && points.contains(&p3) {
                            count += 1;
                        }
                    }

                }
            }
        }
    }

    println!("{}", count);
    Ok(())
}