//! Aetherheim command-line entry point.

#![forbid(unsafe_code)]

use std::env;
use std::process::ExitCode;

fn print_help() {
    println!("Aetherheim {}", aetherheim::version());
    println!("Security-first content operating system foundation");
    println!();
    println!("USAGE:");
    println!("    aetherheim [--version|doctor|help]");
}

fn doctor() {
    println!("version={}", aetherheim::version());
    println!("dependency-policy=minimal-reviewed-exact-pins");
    println!("publishing=disabled");
    println!("status=foundation-only");
}

fn main() -> ExitCode {
    let mut args = env::args_os().skip(1);
    let command = args.next();
    if args.next().is_some() {
        eprintln!("unexpected arguments");
        return ExitCode::from(2);
    }
    match command.as_deref().map(|value| value.to_str().unwrap_or("")) {
        None | Some("help" | "--help" | "-h") => print_help(),
        Some("--version" | "-V") => println!("aetherheim {}", aetherheim::version()),
        Some("doctor") => doctor(),
        Some(_) => {
            eprintln!("unknown command");
            return ExitCode::from(2);
        }
    }
    ExitCode::SUCCESS
}
