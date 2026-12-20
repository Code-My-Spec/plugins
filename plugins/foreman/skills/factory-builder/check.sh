#!/bin/sh
# Checks a factory.json by starting the engine on a spare port. Prints the engine's complaint if it refuses.
#   sh check.sh path/to/factory.json      (HARNESS=path/to/harness, built from github.com/Code-My-Spec/factory)
config="${1:?usage: check.sh path/to/factory.json}"
harness="${HARNESS:-$(command -v harness || echo target/release/harness)}"
[ -x "$harness" ] || { echo "no harness at $harness: build it with cargo build --release --workspace, or set HARNESS"; exit 2; }
port=$((20000 + $$ % 20000))
tmp=$(mktemp -d)
"$harness" serve "$config" --db "$tmp/check.db" --port "$port" >"$tmp/out" 2>&1 &
pid=$!
ok=1
for _ in 1 2 3 4 5 6 7 8 9 10; do
  if curl -s "localhost:$port/config" >"$tmp/config" 2>/dev/null && [ -s "$tmp/config" ]; then ok=0; break; fi
  kill -0 "$pid" 2>/dev/null || break
  sleep 0.3
done
kill "$pid" 2>/dev/null
wait "$pid" 2>/dev/null
if [ "$ok" = 0 ]; then
  echo "ok: $config"
else
  echo "refused: $config"; cat "$tmp/out"
fi
rm -rf "$tmp"
exit "$ok"
