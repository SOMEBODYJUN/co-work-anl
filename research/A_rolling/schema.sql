PRAGMA foreign_keys=ON;
CREATE TABLE meta(key TEXT PRIMARY KEY,value TEXT NOT NULL);
CREATE TABLE sources(id TEXT PRIMARY KEY,thread TEXT NOT NULL,kind TEXT NOT NULL,ordinal INTEGER NOT NULL,raw TEXT NOT NULL);
CREATE INDEX source_thread ON sources(thread,ordinal);
CREATE TABLE blocks(id TEXT PRIMARY KEY,source TEXT NOT NULL REFERENCES sources(id),field TEXT NOT NULL,ordinal INTEGER NOT NULL,start INTEGER NOT NULL,end INTEGER NOT NULL,text TEXT NOT NULL);
CREATE INDEX block_source ON blocks(source,field,ordinal);
CREATE TABLE legacy(id TEXT PRIMARY KEY,path TEXT NOT NULL,raw TEXT NOT NULL);
CREATE TABLE rounds(seq INTEGER PRIMARY KEY,kind TEXT NOT NULL,thread TEXT REFERENCES sources(id),task TEXT NOT NULL,folder TEXT NOT NULL,input TEXT NOT NULL,artifacts TEXT NOT NULL,changes TEXT NOT NULL,handoff TEXT NOT NULL,digest TEXT NOT NULL,created TEXT NOT NULL);
CREATE UNIQUE INDEX completed_thread ON rounds(thread) WHERE kind='article';
CREATE TABLE categories(id TEXT PRIMARY KEY,name TEXT NOT NULL UNIQUE,definition TEXT NOT NULL,detail TEXT NOT NULL,seq INTEGER NOT NULL);
CREATE TABLE category_history(id TEXT NOT NULL REFERENCES categories(id),seq INTEGER NOT NULL,detail TEXT NOT NULL,PRIMARY KEY(id,seq));
CREATE TABLE reports(id TEXT NOT NULL,version INTEGER NOT NULL,title TEXT NOT NULL,body TEXT NOT NULL,seq INTEGER NOT NULL,PRIMARY KEY(id,version));
CREATE TABLE claims(id TEXT NOT NULL,version INTEGER NOT NULL,title TEXT NOT NULL,summary TEXT NOT NULL,report_id TEXT NOT NULL,report_version INTEGER NOT NULL,seq INTEGER NOT NULL,PRIMARY KEY(id,version),FOREIGN KEY(report_id,report_version) REFERENCES reports(id,version));
CREATE TABLE claim_categories(id TEXT NOT NULL,version INTEGER NOT NULL,category TEXT NOT NULL REFERENCES categories(id),PRIMARY KEY(id,version,category),FOREIGN KEY(id,version) REFERENCES claims(id,version));
CREATE INDEX claim_category ON claim_categories(category,id,version);
CREATE TABLE report_dependencies(id TEXT NOT NULL,version INTEGER NOT NULL,dep_id TEXT NOT NULL,dep_version INTEGER NOT NULL,PRIMARY KEY(id,version,dep_id,dep_version),FOREIGN KEY(id,version) REFERENCES reports(id,version),FOREIGN KEY(dep_id,dep_version) REFERENCES reports(id,version));
CREATE TABLE observations(id INTEGER PRIMARY KEY,seq INTEGER NOT NULL REFERENCES rounds(seq),text TEXT NOT NULL);
-- Open semantic records preserve discoveries that do not yet fit the stable
-- claim/observation/category tables. `data` is intentionally JSON so a new
-- event, actor, condition or inference can be retained without a schema edit.
CREATE TABLE semantic_records(seq INTEGER NOT NULL REFERENCES rounds(seq),record_id TEXT NOT NULL,kind TEXT NOT NULL,text TEXT NOT NULL,data TEXT NOT NULL,PRIMARY KEY(seq,record_id));
CREATE INDEX semantic_kind ON semantic_records(kind);
-- Optional links are derived from citations or familiar payload fields. The
-- semantic JSON remains open; no event/actor/condition schema is imposed.
CREATE TABLE semantic_links(seq INTEGER NOT NULL,record_id TEXT NOT NULL,kind TEXT NOT NULL,target TEXT NOT NULL,version INTEGER NOT NULL DEFAULT 0,PRIMARY KEY(seq,record_id,kind,target,version),FOREIGN KEY(seq,record_id) REFERENCES semantic_records(seq,record_id));
CREATE INDEX semantic_target ON semantic_links(kind,target,version);
CREATE TABLE observation_categories(observation INTEGER NOT NULL REFERENCES observations(id),category TEXT NOT NULL REFERENCES categories(id),PRIMARY KEY(observation,category));
CREATE INDEX observation_category ON observation_categories(category,observation);
CREATE TABLE observation_claims(observation INTEGER NOT NULL REFERENCES observations(id),claim TEXT NOT NULL,PRIMARY KEY(observation,claim));
CREATE INDEX obs_claim ON observation_claims(claim);
CREATE TABLE evidence(kind TEXT NOT NULL,id TEXT NOT NULL,version INTEGER NOT NULL,block TEXT NOT NULL REFERENCES blocks(id),PRIMARY KEY(kind,id,version,block));
CREATE INDEX evidence_block ON evidence(block,kind,id,version);
CREATE TABLE relations(seq INTEGER NOT NULL REFERENCES rounds(seq),from_claim TEXT NOT NULL,to_claim TEXT NOT NULL,relation TEXT NOT NULL,note TEXT NOT NULL);
CREATE VIEW current_claims AS SELECT c.* FROM claims c JOIN (SELECT id,max(version) v FROM claims GROUP BY id) h ON c.id=h.id AND c.version=h.v;
CREATE VIEW current_reports AS SELECT c.* FROM reports c JOIN (SELECT id,max(version) v FROM reports GROUP BY id) h ON c.id=h.id AND c.version=h.v;
PRAGMA user_version=2;
