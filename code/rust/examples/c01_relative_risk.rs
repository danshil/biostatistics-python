struct Group {
    fail: f64,
    total: f64,
}

impl Group {
    fn risk(&self) -> f64 {
        self.fail / self.total
    }
}

fn main() {
    let avoidance = Group { fail: 36.0, total: 263.0 };
    let consumption = Group { fail: 5.0, total: 267.0 };
    println!("RR = {:.2}", avoidance.risk() / consumption.risk());
}
