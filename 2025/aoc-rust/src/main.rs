use std::io::{self, BufRead};

enum Diretction {
    Left,
    Right,
}

struct Rotation {
    amount: i32,
    direction: Diretction,
}

fn main() {
    let stdin = io::stdin();
    let handle = stdin.lock();

    let mut rotations = Vec::new();

    for line in handle.lines() {
        let content: String = line.unwrap();
        let raw_direction = content.chars().nth(0).unwrap();

        rotations.push(Rotation 
            {
                amount: content[1..].parse().unwrap(),
                direction: if raw_direction == 'L' {Diretction::Left} else {Diretction::Right}
            }
            );
    }

    let mut total: i32 = 50;
    let mut count: i32 = 0;
    for rot in rotations.iter() {
        let change = match rot.direction {
            Diretction::Left => -1 * rot.amount,
            Diretction::Right => rot.amount,
        };

        println!("curent position {} change {}", total, change);

        if total + change >= 100 {
            let local_change = change - (100 - total);
            let offset = if total == 100 { 0 } else {1};
            count += offset + local_change / 100;
            println!("moved pasted 100 {} times. total change: {}", 1 + local_change / 100, change);
        } else if total + change <= 0 {
            let local_change = change + total;
            let offset = if total == 0 { 0 } else {1};
            count += offset + (local_change.abs() / 100);
            println!("moved pasted 100 {} times. total change: {}", 1 + local_change / 100, change);
        }

        total = total + change;


        println!( "total {} total div {}", total, (total % 100) + 100);
        total = ((total % 100) + 100) % 100;
        println!();
    }
    
    println!("{}", count);



}
