import { env } from "cloudflare:workers";
import { and, eq } from "drizzle-orm";
import { getDb } from "@/db";
import { settings } from "@/db/schema";

export const defaults={registrationOpen:"true",votingOpen:"false",votingClosed:"false",questionKk:"Ұсынылған «Шахтинск қаласының бас жоспары. Түзету» жобасын қолдайсыз ба?",questionRu:"Поддерживаете ли Вы представленный проект «Генеральный план города Шахтинска. Корректировка»?"};
export function db(){return getDb()}
export async function sha256(value:string){const buf=await crypto.subtle.digest("SHA-256",new TextEncoder().encode(value));return [...new Uint8Array(buf)].map(b=>b.toString(16).padStart(2,"0")).join("")}
export async function getSettings(){const rows=await db().select().from(settings);const map=Object.fromEntries(rows.map(r=>[r.key,r.value]));return {...defaults,...map,registrationOpen:(map.registrationOpen??defaults.registrationOpen)==="true",votingOpen:(map.votingOpen??defaults.votingOpen)==="true",votingClosed:(map.votingClosed??defaults.votingClosed)==="true"}}
export async function setSetting(key:string,value:string){await db().insert(settings).values({key,value,updatedAt:new Date()}).onConflictDoUpdate({target:settings.key,set:{value,updatedAt:new Date()}})}
function bytesToB64(bytes:Uint8Array){let s="";for(const b of bytes)s+=String.fromCharCode(b);return btoa(s).replace(/=/g,"").replace(/\+/g,"-").replace(/\//g,"_")}
function b64ToBytes(s:string){s=s.replace(/-/g,"+").replace(/_/g,"/");while(s.length%4)s+="=";return Uint8Array.from(atob(s),c=>c.charCodeAt(0))}
async function hmac(message:string){const secret=(env as unknown as Record<string,string>).ADMIN_SESSION_SECRET||"missing";const key=await crypto.subtle.importKey("raw",new TextEncoder().encode(secret),{name:"HMAC",hash:"SHA-256"},false,["sign"]);return bytesToB64(new Uint8Array(await crypto.subtle.sign("HMAC",key,new TextEncoder().encode(message))))}
export async function makeSession(){const payload=bytesToB64(new TextEncoder().encode(JSON.stringify({exp:Date.now()+8*60*60*1000})));return `${payload}.${await hmac(payload)}`}
export async function isAdmin(request:Request){const cookie=request.headers.get("cookie")||"";const token=cookie.match(/(?:^|; )admin_session=([^;]+)/)?.[1];if(!token)return false;const[p,s]=token.split(".");if(!p||!s||await hmac(p)!==s)return false;try{return JSON.parse(new TextDecoder().decode(b64ToBytes(p))).exp>Date.now()}catch{return false}}
export async function verifyPassword(password:string){const stored=(env as unknown as Record<string,string>).ADMIN_PASSWORD_HASH||"";const [salt,iterations,expected]=stored.split(":");if(!salt||!iterations||!expected)return false;const key=await crypto.subtle.importKey("raw",new TextEncoder().encode(password),"PBKDF2",false,["deriveBits"]);const bits=await crypto.subtle.deriveBits({name:"PBKDF2",hash:"SHA-256",salt:b64ToBytes(salt),iterations:Number(iterations)},key,256);return bytesToB64(new Uint8Array(bits))===expected}
export const json=(data:unknown,status=200)=>Response.json(data,{status,headers:{"cache-control":"no-store"}});
