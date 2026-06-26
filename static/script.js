

function renderDataModel(model) {

    let html = "<h3>Data Model</h3>";

    // ===== Entities =====

    model.entities.forEach(entity => {

        html += `
            <div class="entity-card">

                <h4>${entity.name}</h4>

                <strong>Attributes</strong>

                <ul>
                    ${entity.attributes
                        .map(attr => `<li>${attr}</li>`)
                        .join("")}
                </ul>

                <p>
                    <strong>Primary Key:</strong>
                    ${entity.primary_key}
                </p>

                <p>
                    <strong>Foreign Keys:</strong>
                </p>

                <ul>
                    ${
                        entity.foreign_keys.length > 0
                        ?
                        entity.foreign_keys
                            .map(fk => `
                                <li>
                                    ${fk.column} → ${fk.references}
                                </li>
                            `)
                            .join("")
                        :
                        "<li>None</li>"
                    }
                </ul>

            </div>
        `;
    });

    // ===== Relationships =====

    html += `
        <h3>Relationships</h3>

        <div class="entity-card">

            <ul>
                ${
                    model.relationships
                        .map(rel => `
                            <li>
                                <strong>${rel.from}</strong>
                                →
                                <strong>${rel.to}</strong>

                                (${rel.type.replaceAll("_", " ")})
                            </li>
                        `)
                        .join("")
                }
            </ul>

        </div>
    `;

    return html;
}
function renderETL(etl) {

    return `
        <h3>ETL Design</h3>

        <p>
            <strong>Source:</strong>
            ${etl.source.type}
        </p>

        <p>
            <strong>Storage:</strong>
            ${etl.storage.type}
        </p>

        <h4>Transformations</h4>

        <ul>
            ${etl.transformations
                .map(t => `<li>${t}</li>`)
                .join("")}
        </ul>
    `;
}

function renderPySpark(code) {

    return `
        <h3>PySpark Code</h3>

        <p>${code.description}</p>

        <pre>
${code.code}
        </pre>
    `;
}

function renderQuality(review) {

    return `
        <h3>Quality Review</h3>

        <h4>Recommendations</h4>

        <ul>
            ${review.recommendations
                .map(r => `<li>${r}</li>`)
                .join("")}
        </ul>
    `;
}

function renderDocumentation(doc) {

    return `
        <h3>Documentation</h3>

        <h4>Pipeline Overview</h4>
        <p>${doc.pipeline_overview}</p>

        <h4>Business Requirement</h4>
        <p>${doc.business_requirement}</p>

        <h4>ETL Architecture</h4>
        <p>${doc.etl_architecture}</p>
    `;
}


function addLoadingMessage() {

    const chat =
        document.getElementById("chat-container");

    const div =
        document.createElement("div");

    div.className = "agent-message";

    div.id = "loading-message";

    div.innerHTML = `
        <div class="spinner-container">
            <div class="spinner"></div>
            <span> Data Model → ETL Design → PySpark → Quality Review → Documentation </span>
        </div>
    `;

    chat.appendChild(div);

    chat.scrollTop = chat.scrollHeight;
}

function removeLoadingMessage() {

    const loading =
        document.getElementById("loading-message");

    if (loading) {
        loading.remove();
    }
}


function addMessage(sender, content) {

    const chat =
        document.getElementById("chat-container");

    const div =
        document.createElement("div");

    div.className = sender;

    div.innerHTML = content;

    chat.appendChild(div);

    chat.scrollTop = chat.scrollHeight;
}

let currentPhase = "clarify";

async function sendMessage() {

    const input =
        document.getElementById("message-input");

    const message = input.value;

    if (!message.trim()) {
        return;
    }

    addMessage(
        "user-message",
        message
    );

    input.value = "";

    if (currentPhase === "clarify") {

        const response =
            await fetch(
                "/clarify",
                {
                    method: "POST",
                    headers: {
                        "Content-Type":
                        "application/json"
                    },
                    body: JSON.stringify({
                        request: message
                    })
                }
            );

        if (!response.ok) {

            const error = await response.json();

            addMessage(
                "agent-message",
                `❌ Error: ${error.error}`
            );

            return;
        }

        const data =
            await response.json();
        

        addMessage(
            "agent-message",
            data.questions
        );

        currentPhase = "generate";
    }

    else {

        addLoadingMessage();

        const response =
            await fetch(
                "/generate",
                {
                    method: "POST",
                    headers: {
                        "Content-Type":
                        "application/json"
                    },
                    body: JSON.stringify({
                        answers: message
                    })
                }
            );

        removeLoadingMessage();
        
        if (!response.ok) {

            const error = await response.json();

            addMessage(
                "agent-message",
                `❌ Error: ${error.error}`
            );

            return;
        }
            
        const data =
            await response.json();

       addMessage(
        "agent-message",

        renderDataModel(data.data_model)
        +
        renderETL(data.etl_design)
        +
        renderPySpark(data.pyspark_code)
        +
        renderQuality(data.quality_review)
        +
        renderDocumentation(data.documentation)
    );

        currentPhase = "clarify";
    }
}

async function sendRequest() {

    const request = document
        .getElementById("request")
        .value;

    const response = await fetch(
        "/clarify",
        {
            method: "POST",
            headers: {
                "Content-Type":
                "application/json"
            },
            body: JSON.stringify({
                request: request
            })
        }
    );

    const data = await response.json();

    document
        .getElementById("chat")
        .innerText =
        data.questions;
}

