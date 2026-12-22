-- ============================================================
-- IP 定位自評 — 經作答者同意後傳送的結果
-- ============================================================
-- WHY:
--   symcio.tw/ip/ 的 30 題自評原本只在瀏覽器內計分，Symcio 收不到任何結果，
--   無法依試用回饋改進題目，也無法在作答者留下 email 時與其聯絡。
--
-- WHAT:
--   ip_self_assessments：作答者在結果頁勾選同意後，才寫入一筆。
--   存作答、伺服器重算的分數、自願填寫的稱呼與 email、轉介代碼、同意紀錄、保存期限。
--   不存 IP 位址與 User-Agent。
--
-- HOW:
--   CREATE TABLE IF NOT EXISTS，可重複執行。
--   啟用 RLS 且不建 policy（只有 service_role 可存取，內含個資）。
--   內容不可修改（trigger 擋 UPDATE）；允許 DELETE，供當事人要求刪除與到期刪除使用。
--   由 symcio 站台 /api/ip-assessment 寫入、/admin/ip 讀取。
-- ============================================================

CREATE TABLE IF NOT EXISTS ip_self_assessments (
  id                     UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  created_at             TIMESTAMPTZ NOT NULL DEFAULT NOW(),
  questionnaire_version  VARCHAR(20) NOT NULL,          -- 題庫版本，例：0.1
  answers                JSONB NOT NULL,                -- 題號 → 1–5，例：{"C1":4,...}
  scores                 JSONB NOT NULL,                -- 構面代碼 → 0–100，例：{"C":80,...}
  influence              NUMERIC(5,1),                  -- 影響力（自評）＝C、P、K 平均
  monetization           NUMERIC(5,1),                  -- 變現力（自評）＝B
  stability              NUMERIC(5,1),                  -- 穩定性（自評）＝D、S 平均
  top1                   VARCHAR(2),                    -- 最強構面代碼
  top2                   VARCHAR(2),                    -- 次強構面代碼
  display_name           VARCHAR(100),                  -- 自願填寫
  email                  VARCHAR(255),                  -- 自願填寫
  ref                    VARCHAR(64),                   -- 轉介代碼，來自網址 ?ref=
  consent_at             TIMESTAMPTZ NOT NULL,          -- 同意時間
  consent_version        VARCHAR(40) NOT NULL,          -- 當時顯示的告知文字版本
  delete_after           DATE NOT NULL                  -- 保存期限，到期由後台刪除
);

CREATE INDEX IF NOT EXISTS idx_ip_self_assessments_created_at ON ip_self_assessments(created_at DESC);
CREATE INDEX IF NOT EXISTS idx_ip_self_assessments_ref ON ip_self_assessments(ref);
CREATE INDEX IF NOT EXISTS idx_ip_self_assessments_delete_after ON ip_self_assessments(delete_after);

ALTER TABLE ip_self_assessments ENABLE ROW LEVEL SECURITY;

-- 內容不可修改：分數與同意紀錄寫入後即固定
CREATE OR REPLACE FUNCTION ip_self_assessments_no_update() RETURNS trigger AS $$
BEGIN
  RAISE EXCEPTION 'ip_self_assessments 不可修改；如需更正請刪除後由當事人重新送出';
END;
$$ LANGUAGE plpgsql;

DROP TRIGGER IF EXISTS trg_ip_self_assessments_no_update ON ip_self_assessments;
CREATE TRIGGER trg_ip_self_assessments_no_update
  BEFORE UPDATE ON ip_self_assessments
  FOR EACH ROW EXECUTE FUNCTION ip_self_assessments_no_update();

COMMENT ON TABLE ip_self_assessments IS 'IP 定位自評（試用版）經同意傳送的結果。自評分數，無信度與效度驗證，不得用於聘用、診斷或對外排名，不併入 IP 價值三角。';
COMMENT ON COLUMN ip_self_assessments.scores IS '由伺服器依 questionnaire.json 重算，不採信瀏覽器送來的分數。';
COMMENT ON COLUMN ip_self_assessments.delete_after IS '預設為送出日起 12 個月。';
