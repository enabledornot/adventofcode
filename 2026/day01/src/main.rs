use std::fs::File;
use std::io::{BufRead, BufReader};
use std::cmp::Reverse;

fn main() -> Result<(), std::io::Error>{
    let file = File::open("input.txt")?;
    let read = BufReader::new(file);
    let mut ary: [i32; 1000] = [0; 1000];
    for str in read.lines() {
        let num: i32 = str?.parse().unwrap();
        ary[num as usize] += 1;
    }
    let mut sorted = ary.iter().enumerate().filter(|&x| x.1 > &0).collect::<Vec<_>>();
    sorted.sort_by_key(|k| Reverse(k.1));
    // sorted.sort();
    println!("{:?}", sorted);
    println!("{:?}", sorted[0].0 * sorted[1].0 * sorted[2].0);
    println!("{:?}",sorted[sorted.len()-1].0 * sorted[sorted.len()-2].0 * sorted[sorted.len()-3].0);
    Ok(())
}