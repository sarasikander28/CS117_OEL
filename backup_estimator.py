"""Backup Estimator CLI tool with input validation, fit check, and low-space warning."""
# Feature: backup copies multiplier and low-space warning (< 15% free storage)


def prompt_positive_float(prompt: str) -> float:
    while True:
        raw = input(prompt).strip()
        try:
            value = float(raw)
        except ValueError:
            print("Invalid input: please enter a numeric value.")
            continue
        if value <= 0:
            print("Invalid input: value must be greater than zero.")
            continue
        return value


def prompt_positive_int(prompt: str) -> int:
    while True:
        raw = input(prompt).strip()
        try:
            value = int(raw)
        except ValueError:
            print("Invalid input: please enter a whole number.")
            continue
        if value <= 0:
            print("Invalid input: number of files must be greater than zero.")
            continue
        return value


def main() -> None:
    print("=== Lab Backup Estimator ===")
    num_files = prompt_positive_int("Number of files: ")

    total_mb = 0.0
    for i in range(1, num_files + 1):
        size_mb = prompt_positive_float(f"Size of file {i} (MB): ")
        total_mb += size_mb

    available_gb = prompt_positive_float("Available storage (GB): ")
    speed_mbps = prompt_positive_float("Transfer speed (Mbps): ")

    # Custom feature: optional backup copies multiplier (default 1)
    copies_raw = input("Number of backup copies [default 1]: ").strip()
    if copies_raw == "":
        copies = 1
    else:
        try:
            copies = int(copies_raw)
            if copies <= 0:
                print("Copies must be >= 1; defaulting to 1.")
                copies = 1
        except ValueError:
            print("Invalid copies input; defaulting to 1.")
            copies = 1

    total_backup_mb = total_mb * copies
    available_mb = available_gb * 1024.0
    estimated_seconds = (total_backup_mb * 8.0) / speed_mbps

    print("\n--- Summary ---")
    print(f"Total backup size ({copies} copy/copies): {total_backup_mb:.2f} MB")
    print(f"Available storage: {available_mb:.2f} MB ({available_gb:.2f} GB)")
    print(f"Estimated transfer time: {estimated_seconds:.2f} seconds")

    if total_backup_mb <= available_mb:
        print("Result: Backup FITS in available storage.")
        remaining_ratio = (available_mb - total_backup_mb) / available_mb
        if remaining_ratio < 0.15:
            print("Warning: Low space after backup (< 15% free storage remaining).")
    else:
        shortage_mb = total_backup_mb - available_mb
        print(f"Result: Backup DOES NOT FIT (short by {shortage_mb:.2f} MB).")


if __name__ == "__main__":
    main()
