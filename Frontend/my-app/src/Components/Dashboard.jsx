import React, { useEffect, useMemo, useState, useCallback } from "react";
import createInstance from "../api/axiosinstance"; // adjust this path to wherever your axios instance file lives
import "./css/Dashboard.css"; 

// Maps each backend "reason" string to a stamp glyph + css modifier class
const REASON_META = {
  "missing in system b": { glyph: "⌀", cls: "missing", label: "Missing in B" },
  "invalid reference": { glyph: "⚑", cls: "invalid", label: "Invalid Ref" },
  "duplicate entry": { glyph: "≡", cls: "duplicate", label: "Duplicate" },
  "value mismatch": { glyph: "≠", cls: "mismatch", label: "Value Mismatch" },
};

function reasonMeta(reason) {
  if (!reason) return { glyph: "?", cls: "unknown", label: "Unknown" };
  return (
    REASON_META[reason.toLowerCase()] || {
      glyph: "?",
      cls: "unknown",
      label: reason,
    }
  );
}

function formatValue(v) {
  if (v === null || v === undefined) return "—";
  return Number(v).toLocaleString(undefined, {
    minimumFractionDigits: 2,
    maximumFractionDigits: 2,
  });
}

export default function DisagreementsDashboard() {
  const [rows, setRows] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  const [reason, setReason] = useState("");
  const [org, setOrg] = useState("");
  const [sortField, setSortField] = useState("");
  const [sortDir, setSortDir] = useState("asc"); // "asc" | "desc"

  const api = useMemo(() => createInstance("api_instance"), []);

  const fetchData = useCallback(async () => {
    setLoading(true);
    setError(null);
    try {
      const params = {};
      if (reason) params.reason = reason;
      if (org) params.org = org;
      if (sortField) params.sort = sortDir === "desc" ? `-${sortField}` : sortField;

      const res = await api.get("api/disagreements/", { params });
      setRows(Array.isArray(res.data) ? res.data : []);
    } catch (err) {
        console.error("Error fetching disagreements:", err);
      setError(
        err?.response?.data?.detail ||
          err?.message ||
          "Could not reach the comparison service."
      );
    } finally {
      setLoading(false);
    }
  }, [api, reason, org, sortField, sortDir]);

  useEffect(() => {
    fetchData();
  }, [fetchData]);

  const counts = useMemo(() => {
    const tally = {};
    for (const row of rows) {
      const key = (row.reason || "unknown").toLowerCase();
      tally[key] = (tally[key] || 0) + 1;
    }
    return tally;
  }, [rows]);

  const toggleSort = (field) => {
    if (sortField !== field) {
      setSortField(field);
      setSortDir("asc");
    } else if (sortDir === "asc") {
      setSortDir("desc");
    } else {
      setSortField("");
      setSortDir("asc");
    }
  };

  const clearFilters = () => {
    setReason("");
    setOrg("");
    setSortField("");
    setSortDir("asc");
  };

  return (
    <div className="ledger">
      <header className="ledger-header">
        <div className="ledger-title-block">
          <span className="ledger-eyebrow">System A ⇄ System B</span>
          <h1 className="ledger-title">Reconciliation Ledger</h1>
          <p className="ledger-sub">
            Every record the two systems disagree about, in one place.
          </p>
        </div>

        <div className="ledger-tally-strip" aria-label="Disagreement counts by type">
          {Object.entries(REASON_META).map(([key, meta]) => (
            <div key={key} className={`tally tally--${meta.cls}`}>
              <span className="tally-glyph">{meta.glyph}</span>
              <span className="tally-count">{counts[key] || 0}</span>
              <span className="tally-label">{meta.label}</span>
            </div>
          ))}
        </div>
      </header>

      <section className="ledger-controls" aria-label="Filters">
        <div className="control">
          <label htmlFor="reason-filter">Reason</label>
          <select
            id="reason-filter"
            value={reason}
            onChange={(e) => setReason(e.target.value)}
          >
            <option value="">All reasons</option>
            <option value="Missing in System B">Missing in System B</option>
            <option value="Invalid Reference">Invalid Reference</option>
            <option value="Duplicate Entry">Duplicate Entry</option>
            <option value="Value Mismatch">Value Mismatch</option>
          </select>
        </div>

        <div className="control">
          <label htmlFor="org-filter">Organization</label>
          <input
            id="org-filter"
            type="text"
            placeholder="e.g. ORG-04"
            value={org}
            onChange={(e) => setOrg(e.target.value)}
          />
        </div>

        <button type="button" className="ledger-clear" onClick={clearFilters}>
          Clear filters
        </button>

        <button type="button" className="ledger-refresh" onClick={fetchData}>
          Refresh
        </button>
      </section>

      <section className="ledger-table-wrap">
        {loading && <div className="ledger-state">Reading the ledger…</div>}

        {!loading && error && (
          <div className="ledger-state ledger-state--error">
            Couldn't load disagreements: {error}
          </div>
        )}

        {!loading && !error && rows.length === 0 && (
          <div className="ledger-state">
            No disagreements match these filters. Either everything reconciles,
            or it's time to widen the search.
          </div>
        )}

        {!loading && !error && rows.length > 0 && (
          <table className="ledger-table">
            <thead>
              <tr>
                <th onClick={() => toggleSort("record_id")} className="sortable">
                  Record ID {sortField === "record_id" && (sortDir === "asc" ? "↑" : "↓")}
                </th>
                <th>Reason</th>
                <th onClick={() => toggleSort("system_a_value")} className="sortable">
                  System A {sortField === "system_a_value" && (sortDir === "asc" ? "↑" : "↓")}
                </th>
                <th onClick={() => toggleSort("system_b_value")} className="sortable">
                  System B {sortField === "system_b_value" && (sortDir === "asc" ? "↑" : "↓")}
                </th>
                <th>Location</th>
                <th>Org</th>
              </tr>
            </thead>
            <tbody>
              {rows.map((row, idx) => {
                const meta = reasonMeta(row.reason);
                return (
                  <tr key={`${row.record_id}-${idx}`}>
                    <td className="mono">{row.record_id || "—"}</td>
                    <td>
                      <span className={`stamp stamp--${meta.cls}`}>
                        <span className="stamp-glyph">{meta.glyph}</span>
                        {row.reason}
                      </span>
                    </td>
                    <td className="mono num">{formatValue(row.system_a_value)}</td>
                    <td className="mono num">{formatValue(row.system_b_value)}</td>
                    <td>{row.location || "—"}</td>
                    <td>{row.organization || "—"}</td>
                  </tr>
                );
              })}
            </tbody>
          </table>
        )}
      </section>

      <footer className="ledger-footer">
        <span>{rows.length} entr{rows.length === 1 ? "y" : "ies"} shown</span>
      </footer>
    </div>
  );
}