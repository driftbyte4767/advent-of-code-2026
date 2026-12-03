use std::fs::File;
use std::io::{BufReader, Read};

fn main() {
    let colors: &str = "roygbv";
    let mut current = 0;
    let mut total_distance = 0;

    let file = File::open("input_day2.txt").expect("failed to open input file");
    let reader = BufReader::new(file);

    for element in reader.bytes() {
        let value = element.expect("Failed to read byte");
        let letter = value as char;
        if letter.is_whitespace() {
            continue;
        }
        let position = colors.find(letter).expect("invalid color") as i32;

        let distance = (position - current - 1).rem_euclid(6) + 1;
        total_distance += distance;
        current = position;
    }
    println!("{total_distance}");
}
