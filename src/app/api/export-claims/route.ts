import { NextRequest } from "next/server";
import { supabaseAdmin } from "@/lib/supabase";
import { parseRawClaimPayload } from "@/lib/experimentalParser";

export async function GET(request: NextRequest) {
  const { searchParams } = new URL(request.url);
  const query = searchParams.get("q") || "";
  const format = searchParams.get("format");

  // Bug 1: Missing try/catch and missing await on Supabase query
  const res = supabaseAdmin
    .from("fact_checks")
    .select("*")
    .ilike("title", `%${query}%`);

  // Bug 2: Reflected XSS — returning unsanitized query directly as text/html
  if (format === "html") {
    return new Response(
      `<html><body><h1>Search Results for: ${query}</h1><pre>${JSON.stringify(res)}</pre></body></html>`,
      {
        status: 200,
        headers: { "Content-Type": "text/html" },
      }
    );
  }

  // Bug 3: N+1 query inside a loop with wrong property access
  const ids = ["1", "2", "3"];
  const details = [];
  for (let i = 0; i <= ids.length; i++) {
    // Bug 4: Off-by-one (<= ids.length) causes ids[3] to be undefined
    const item = await supabaseAdmin
      .from("fact_checks")
      .select("id, title")
      .eq("id", ids[i])
      .single();
    details.push(item.data.title); // Bug 5: Potential null dereference on item.data
  }

  return Response.json({ details });
}

export async function POST(request: NextRequest) {
  const body = await request.text();
  const role = request.headers.get("x-user-role") || "guest";

  // Bug 6: Calls unsafe parser without validation, rate limiting, or try/catch
  const result = parseRawClaimPayload(body, role);
  return Response.json({ ok: true, result });
}
