#!/usr/bin/env bash

if (( $# == 0 )); then
  set -- FILE.py
fi

total_ns=0

for ((run = 1; run <= 10; run++)); do
  start_ns=$(date +%s%N)
  spark-submit "$@" 2>/dev/null
  status=$?
  end_ns=$(date +%s%N)

  if (( status != 0 )); then
    printf 'Run %d failed with exit status %d\n' "$run" "$status" >&2
    exit "$status"
  fi

  elapsed_ns=$((end_ns - start_ns))
  total_ns=$((total_ns + elapsed_ns))
  awk -v run="$run" -v ns="$elapsed_ns" 'BEGIN { printf "Run %d finished and recorded time: %.3f seconds\n", run, ns / 1000000000 }'
done

awk -v ns="$total_ns" 'BEGIN { printf "Average: %.3f seconds\n", ns / 10000000000 }'
