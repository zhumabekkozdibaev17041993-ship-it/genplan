CREATE TABLE `audit_log` (
	`id` integer PRIMARY KEY AUTOINCREMENT NOT NULL,
	`action` text NOT NULL,
	`details` text,
	`actor` text DEFAULT 'admin' NOT NULL,
	`created_at` integer NOT NULL
);
--> statement-breakpoint
CREATE TABLE `participants` (
	`id` integer PRIMARY KEY AUTOINCREMENT NOT NULL,
	`registration_number` text NOT NULL,
	`full_name` text NOT NULL,
	`normalized_name` text NOT NULL,
	`category` text NOT NULL,
	`organization` text,
	`access_token_hash` text NOT NULL,
	`fingerprint_hash` text,
	`suspicious` integer DEFAULT false NOT NULL,
	`suspicious_reason` text,
	`source` text DEFAULT 'self' NOT NULL,
	`created_at` integer NOT NULL
);
--> statement-breakpoint
CREATE UNIQUE INDEX `participants_registration_number_unique` ON `participants` (`registration_number`);--> statement-breakpoint
CREATE UNIQUE INDEX `participants_access_token_hash_unique` ON `participants` (`access_token_hash`);--> statement-breakpoint
CREATE TABLE `settings` (
	`key` text PRIMARY KEY NOT NULL,
	`value` text NOT NULL,
	`updated_at` integer NOT NULL
);
--> statement-breakpoint
CREATE TABLE `votes` (
	`id` integer PRIMARY KEY AUTOINCREMENT NOT NULL,
	`participant_id` integer NOT NULL,
	`choice` text NOT NULL,
	`comment` text,
	`created_at` integer NOT NULL,
	FOREIGN KEY (`participant_id`) REFERENCES `participants`(`id`) ON UPDATE no action ON DELETE no action
);
--> statement-breakpoint
CREATE UNIQUE INDEX `votes_participant_unique` ON `votes` (`participant_id`);