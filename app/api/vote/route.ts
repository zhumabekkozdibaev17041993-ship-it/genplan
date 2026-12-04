import { eq } from "drizzle-orm";
import { participants, votes } from "@/db/schema";
import { db, getSettings, json, sha256 } from "@/lib/server";

export async function POST(request: Request) {
  try {
    const state = await getSettings();
    if (!state.votingOpen || state.votingClosed) return json({ error: "Дауыс беру жабық / Голосование закрыто" }, 403);
    const body = await request.json() as Record<string, string>;
    const choice = String(body.choice || "");
    if (!["support", "oppose", "abstain"].includes(choice)) return json({ error: "Выберите вариант" }, 400);
    const hash = await sha256(String(body.token || ""));
    const person = await db().select({ id: participants.id }).from(participants).where(eq(participants.accessTokenHash, hash)).limit(1);
    if (!person[0]) return json({ error: "Участник не найден" }, 401);
    const existing = await db().select({ id: votes.id }).from(votes).where(eq(votes.participantId, person[0].id)).limit(1);
    if (existing[0]) return json({ error: "Дауыс бұрын берілген / Голос уже подан" }, 409);
    await db().insert(votes).values({ participantId: person[0].id, choice, comment: String(body.comment || "").trim().slice(0, 2000) || null, createdAt: new Date() });
    return json({ ok: true });
  } catch (error) {
    const message = error instanceof Error ? error.message.toLowerCase() : "";
    return json({ error: message.includes("unique") ? "Дауыс бұрын берілген / Голос уже подан" : "Server error" }, message.includes("unique") ? 409 : 500);
  }
}
