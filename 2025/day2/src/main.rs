use std::io::{self, BufRead};
use std::cmp;
fn main() {
    let stdin = io::stdin();
    let handle = stdin.lock();
    let line = handle.lines().nth(0).unwrap().unwrap();
    let vals: Vec<i64> = line.split(",")
                                .flat_map(|x| x.split("-"))
                                .map(String::from)
                                .map(|x| x.parse().unwrap()).collect();

    let invalid_fn = |x: i64| -> bool {
        let num = x.to_string();


        for i in 1..num.len() {
            let first = &num[0..i];
            let mut same: bool = true;

            for j in (i..num.len()).step_by(first.len()) {
                let second = &num[j..cmp::min(j+first.len(), num.len())];
                same &= second == first;
            }
            if same { return true; }
        }
        false
    };


    println!("{}", invalid_fn(2121212121));

    let _ = vals.chunks(2)
        .map(|w| w[1] - w[0])
        .inspect(|x| println!("{}", x));



    let result: i64 = vals.chunks(2)
        .map(|w| (w[0]..w[1]+1))
        .flat_map(|range| 
                    range.into_iter().map(|val| if invalid_fn(val.clone()) { val } else { 0 }))
        .sum();

    println!("{}", result);
}

