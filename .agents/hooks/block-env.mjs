import fs from "node:fs";

const ALLOWED_ENV_NAMES = new Set([
  ".env.example",
  ".env.sample",
  ".env.template",
]);

const PATH_KEYS = new Set([
  "path",
  "file_path",
  "filepath",
  "absolutepath",
  "targetfile",
  "target_file",
  "targetpath",
  "directorypath",
  "searchpath",
  "directory",
  "file",
  "files",
  "pattern",
  "glob",
  "includes",
  "include",
  "uri",
  "source",
  "destination",
]);

const COMMAND_KEYS = new Set([
  "commandline",
  "command",
  "cmd",
  "script",
  "code",
]);

const CONTENT_KEYS = new Set([
  "content",
  "replacement",
  "target",
  "old_string",
  "new_string",
  "old_str",
  "new_str",
  "edits",
  "prompt",
  "message",
  "summary",
]);

function isProtectedEnvSegment(segment) {
  const clean = segment.trim().replace(/^['"`]+|['"`]+$/g, "").toLowerCase();
  if (!clean) return false;
  if (ALLOWED_ENV_NAMES.has(clean)) return false;
  if (clean === ".env" || clean === ".env*" || clean === "*.env" || clean === "*.env*") {
    return true;
  }
  if (clean.startsWith(".env.")) {
    return true;
  }
  return false;
}

function pathTouchesEnv(value) {
  if (typeof value !== "string") return false;
  const normalized = value.replace(/^file:\/\//i, "");
  const segments = normalized.split(/[/\\]+/);
  return segments.some(isProtectedEnvSegment);
}

function commandTouchesEnv(value) {
  if (typeof value !== "string") return false;
  if (/\bdotenv_values\b/i.test(value)) return true;

  const regex =
    /(?:^|[\s"'`=<>()[\]{};|,&:/\\])(\*?\.env(?:\*|\.[a-zA-Z0-9._*-]*)?)(?=$|[\s"'`=<>()[\]{};|,&:/\\])/gi;
  let match;
  while ((match = regex.exec(value)) !== null) {
    if (isProtectedEnvSegment(match[1])) {
      return true;
    }
  }
  return false;
}

function inspectArgs(obj) {
  if (!obj || typeof obj !== "object") return false;

  for (const [key, value] of Object.entries(obj)) {
    const lowerKey = key.toLowerCase();
    if (CONTENT_KEYS.has(lowerKey)) continue;

    if (PATH_KEYS.has(lowerKey)) {
      if (checkValue(value, pathTouchesEnv)) return true;
    } else if (COMMAND_KEYS.has(lowerKey)) {
      if (checkValue(value, commandTouchesEnv)) return true;
    } else if (typeof value === "object" && value !== null) {
      if (inspectArgs(value)) return true;
    }
  }
  return false;
}

function checkValue(value, predicate) {
  if (typeof value === "string") return predicate(value);
  if (Array.isArray(value)) return value.some((item) => checkValue(item, predicate));
  if (value && typeof value === "object") {
    return Object.values(value).some((v) => checkValue(v, predicate));
  }
  return false;
}

try {
  const raw = fs.readFileSync(0, "utf8").trim();
  const payload = raw ? JSON.parse(raw) : {};
  const args = payload?.toolCall?.args ?? {};

  if (inspectArgs(args)) {
    process.stdout.write(
      JSON.stringify({
        decision: "deny",
        reason:
          "Blocked by repo policy: reading, editing, writing, or inspecting .env files is forbidden. Use .env.example instead.",
      }) + "\n"
    );
  } else {
    process.stdout.write("{}\n");
  }
} catch {
  process.stdout.write("{}\n");
}
