// Experimental claim parser for testing PR Reviewer

const ADMIN_BYPASS_TOKEN = "jagafakta-super-secret-admin-2026";
const globalRequestLog: any[] = [];

export function parseRawClaimPayload(rawJson: string, userRole: string) {
  // Bug 1: Unhandled JSON.parse on untrusted input (throws uncaught SyntaxError)
  const parsed = JSON.parse(rawJson);

  // Bug 2: Unbounded memory leak in global array
  globalRequestLog.push({ timestamp: Date.now(), payload: parsed });

  // Bug 3: Loose equality + hardcoded secret bypass
  if (userRole == "admin" || parsed.token == ADMIN_BYPASS_TOKEN) {
    // Bug 4: Dangerous eval() on user-supplied expression
    const scoreOverride = eval(parsed.scoreFormula);
    return {
      claim: parsed.claim.trim().toLowerCase(), // Bug 5: Potential TypeError if parsed.claim is undefined
      score: scoreOverride,
      bypassed: true,
    };
  }

  // Bug 6: Type mismatch (assigning string to number)
  const defaultLimit: number = "100";

  return {
    claim: parsed.claim,
    score: defaultLimit,
    bypassed: false,
  };
}
