import { integer, sqliteTable, text, uniqueIndex } from "drizzle-orm/sqlite-core";

export const participants = sqliteTable("participants", {
  id: integer("id").primaryKey({ autoIncrement: true }),
  registrationNumber: text("registration_number").notNull().unique(),
  fullName: text("full_name").notNull(),
  normalizedName: text("normalized_name").notNull(),
  category: text("category").notNull(),
  organization: text("organization"),
  accessTokenHash: text("access_token_hash").notNull().unique(),
  fingerprintHash: text("fingerprint_hash"),
  suspicious: integer("suspicious", { mode: "boolean" }).notNull().default(false),
  suspiciousReason: text("suspicious_reason"),
  source: text("source").notNull().default("self"),
  createdAt: integer("created_at", { mode: "timestamp_ms" }).notNull(),
});

export const votes = sqliteTable("votes", {
  id: integer("id").primaryKey({ autoIncrement: true }),
  participantId: integer("participant_id").notNull().references(() => participants.id),
  choice: text("choice").notNull(),
  comment: text("comment"),
  createdAt: integer("created_at", { mode: "timestamp_ms" }).notNull(),
}, (table) => [uniqueIndex("votes_participant_unique").on(table.participantId)]);

export const settings = sqliteTable("settings", {
  key: text("key").primaryKey(),
  value: text("value").notNull(),
  updatedAt: integer("updated_at", { mode: "timestamp_ms" }).notNull(),
});

export const auditLog = sqliteTable("audit_log", {
  id: integer("id").primaryKey({ autoIncrement: true }),
  action: text("action").notNull(),
  details: text("details"),
  actor: text("actor").notNull().default("admin"),
  createdAt: integer("created_at", { mode: "timestamp_ms" }).notNull(),
});
