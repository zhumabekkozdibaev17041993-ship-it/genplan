import { eq } from "drizzle-orm";
import { participants, votes } from "@/db/schema";
import { db, json, sha256 } from "@/lib/server";
export async function GET(request:Request){const token=new URL(request.url).searchParams.get("token")||"";if(!token)return json({error:"Not found"},404);const hash=await sha256(token);const rows=await db().select({registrationNumber:participants.registrationNumber,fullName:participants.fullName,voteId:votes.id}).from(participants).leftJoin(votes,eq(votes.participantId,participants.id)).where(eq(participants.accessTokenHash,hash)).limit(1);if(!rows[0])return json({error:"Not found"},404);return json({registrationNumber:rows[0].registrationNumber,fullName:rows[0].fullName,voted:Boolean(rows[0].voteId)})}
