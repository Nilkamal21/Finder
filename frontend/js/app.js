function getCheckedValues(className) {
  return Array.from(
    document.querySelectorAll(`.${className} input:checked`)
  ).map(cb => cb.value);
}

function submitScheme() {
  fetchData({
    age: Number(age.value),
    category: category.value,
    income: Number(income.value),
    state: state.value,
    documents_available: getCheckedValues("documents")
  });
}

function submitScholarship() {
  fetchData({
    education: education.value,
    marks: Number(marks.value),
    category: category.value,
    income: Number(income.value),
    state: state.value,
    documents_available: getCheckedValues("documents")
  });
}

function submitJob() {
  fetchData({
    opportunity_type: opportunity_type.value,
    education: education.value,
    experience_years: Number(experience.value),
    skills: getCheckedValues("skills"),
    work_mode: getCheckedValues("workmode")
  });
}

function fetchData(payload) {
  fetch("http://127.0.0.1:5000/check", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload)
  })
    .then(res => res.json())
    .then(data => renderResults(data.results));
}

function renderResults(results) {
  const resDiv = document.getElementById("results");
  resDiv.innerHTML = "";

  const schemes = results.government_schemes || [];
  const scholarships = results.scholarships || [];
  const jobs = results.jobs_and_internships || [];

  // ================= SCHEMES =================
  schemes.forEach(s => {
    const docs = s.documents || {};
    const availableDocs = docs.available_documents || [];
    const missingDocs = docs.missing_documents || [];
    const totalDocs = availableDocs.length + missingDocs.length;
    const completed = availableDocs.length;
    const percent = totalDocs > 0 ? Math.round((completed / totalDocs) * 100) : 0;

    resDiv.innerHTML += `
      <div class="result scheme-result">
        <h3>${s.name}</h3>
        <p>${s.description || ""}</p>

        <p>💰 <b>Benefit:</b> ₹${s.benefits?.amount ?? "N/A"}</p>

        <p>
          ⏰ <b>Deadline:</b> ${s.deadline?.days_left ?? "N/A"} days
          <span class="badge ${s.deadline?.urgency ?? "safe"}">
            ${(s.deadline?.urgency || "safe").toUpperCase()}
          </span>
        </p>

        <div class="section-title">📄 Document Readiness</div>

        <div style="background:#ddd; border-radius:8px; overflow:hidden; margin-bottom:6px;">
          <div style="
            width:${percent}%;
            background:${percent === 100 ? '#2ecc71' : '#f1c40f'};
            padding:6px;
            color:#000;
            font-size:13px;
            text-align:center;
          ">
            ${completed} / ${totalDocs} documents ready
          </div>
        </div>

        ${
          docs.ready
            ? `<p class="doc-ok">All required documents available ✅</p>`
            : `
              <p class="doc-missing"><b>Missing documents:</b></p>
              ${missingDocs.map((d, idx) => `
                <details style="margin-bottom:6px;">
                  <summary><b>${d.document}</b></summary>
                  <ul>
                    ${d.how_to_get.map(step => `
                      <li><small>${step}</small></li>
                    `).join("")}
                  </ul>
                </details>
              `).join("")}
            `
        }

        <a href="${s.official_link}" target="_blank">
          👉 Click here to apply
        </a>
      </div>
    `;
  });

  // ================= SCHOLARSHIPS =================
  scholarships.forEach(sc => {
    const docs = sc.documents || {};
    const availableDocs = docs.available_documents || [];
    const missingDocs = docs.missing_documents || [];
    const totalDocs = availableDocs.length + missingDocs.length;
    const completed = availableDocs.length;
    const percent = totalDocs > 0 ? Math.round((completed / totalDocs) * 100) : 0;

    resDiv.innerHTML += `
      <div class="result scholarship-result">
        <h3>${sc.name}</h3>
        <p>${sc.description || ""}</p>

        <p>💰 <b>Amount:</b> ₹${sc.benefits?.amount ?? "N/A"}</p>

        <p>
          ⏰ <b>Deadline:</b> ${sc.deadline?.days_left ?? "N/A"} days
          <span class="badge ${sc.deadline?.urgency ?? "safe"}">
            ${(sc.deadline?.urgency || "safe").toUpperCase()}
          </span>
        </p>

        <div class="section-title">📄 Document Readiness</div>

        <div style="background:#ddd; border-radius:8px; overflow:hidden; margin-bottom:6px;">
          <div style="
            width:${percent}%;
            background:${percent === 100 ? '#2ecc71' : '#f1c40f'};
            padding:6px;
            color:#000;
            font-size:13px;
            text-align:center;
          ">
            ${completed} / ${totalDocs} documents ready
          </div>
        </div>

        ${
          docs.ready
            ? `<p class="doc-ok">All required documents available ✅</p>`
            : `
              <p class="doc-missing"><b>Missing documents:</b></p>
              ${missingDocs.map(d => `
                <details style="margin-bottom:6px;">
                  <summary><b>${d.document}</b></summary>
                  <ul>
                    ${d.how_to_get.map(step => `
                      <li><small>${step}</small></li>
                    `).join("")}
                  </ul>
                </details>
              `).join("")}
            `
        }

        <a href="${sc.official_link}" target="_blank">
          👉 Click here to apply
        </a>
      </div>
    `;
  });

  // ================= JOBS & INTERNSHIPS =================
  jobs.forEach(j => {
    resDiv.innerHTML += `
      <div class="result job-result">
        <h3>${j.title}</h3>
        <p><b>🏢 Company:</b> ${j.company}</p>

        <p>
          💼 <b>Package:</b>
          ${
            j.package?.type === "salary"
              ? j.package.lpa + " LPA"
              : "₹" + j.package?.amount_per_month + " / month"
          }
        </p>

        <p>📍 <b>Location:</b> ${j.location}</p>
        <p>🏠 <b>Work Mode:</b> ${j.work_mode?.join(", ")}</p>

        <p>
          🎯 <b>Suitability:</b>
          <span class="badge ${
            j.suitability_level === "High" ? "safe" :
            j.suitability_level === "Medium" ? "warning" : "critical"
          }">
            ${j.suitability_level}
          </span>
        </p>

        <div class="section-title">🛠 Matched Skills</div>
        <p>${j.matched_skills?.join(", ") || "Not enough skills matched"}</p>

        <a href="${j.apply_link}" target="_blank">
          👉 Click here to apply
        </a>
      </div>
    `;
  });

  // ================= NO RESULTS =================
  if (schemes.length === 0 && scholarships.length === 0 && jobs.length === 0) {
    resDiv.innerHTML = `
      <p style="text-align:center; font-weight:bold;">
        No matching opportunities found.
      </p>
    `;
  }
}
