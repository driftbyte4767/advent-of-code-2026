use std::fs;

fn main() {
    let colors: &str = "roygbv";
    let mut current = 0;
    let mut total_distance = 0;
    let content = fs::read_to_string("input_day2.txt").expect("Failed to read input file");
    for letter in content.trim().chars() {
        let position = colors.find(letter).expect("invalid color") as i32;
        let distance = (position - current - 1).rem_euclid(6) + 1;
        total_distance += distance;
        current = position;
    }
    println!("{total_distance}");
}
