const statusLabels = { "in-progress": "In progress", planned: "Planned", complete: "Complete" };

function element(tag, className, text) {
  const node = document.createElement(tag);
  if (className) node.className = className;
  if (text) node.textContent = text;
  return node;
}

function badge(status) {
  return element("span", `badge${status === "complete" ? " good" : status === "in-progress" ? " live" : ""}`, statusLabels[status]);
}

function link(text, href) {
  const node = element("a", "btn", text);
  node.href = href;
  return node;
}

function runCard(run) {
  const card = element("section", "run");
  const heading = element("div", "run-heading");
  heading.append(element("h4", "run-title", run.title), element("span", "badge", run.version));
  card.append(heading);
  const body = element("div", "run-body");
  const info = element("div", "run-info");
  if (run.metrics?.length) {
    const metrics = element("dl", "metrics");
    for (const [label, value] of run.metrics) {
      const item = element("div");
      item.append(element("dt", "", label), element("dd", "", value));
      metrics.append(item);
    }
    info.append(metrics);
  }
  if (run.checkpoint) {
    const checkpoint = element("details", "checkpoint");
    checkpoint.append(element("summary", "", "Checkpoint path"), element("code", "", run.checkpoint));
    info.append(checkpoint);
  }
  if (run.source) info.append(link("View source ↗", run.source));
  body.append(info);
  if (run.image) {
    const figure = element("figure", "run-figure");
    const image = element("img");
    image.src = run.image;
    image.alt = run.imageAlt;
    image.loading = "lazy";
    figure.append(image);
    body.append(figure);
  }
  card.append(body);
  return card;
}

function milestoneCard(milestone, index) {
  const card = element("details", "milestone");
  card.open = milestone.status === "in-progress";
  const summary = element("summary", "milestone-summary");
  summary.append(element("span", "milestone-title", `Week ${index + 1} · ${milestone.title}`), badge(milestone.status));
  card.append(summary);
  const body = element("div", "milestone-body");
  if (milestone.completed?.length) {
    const completed = element("p", "completed");
    completed.append(element("strong", "", "Completed "), document.createTextNode(milestone.completed.join(", ") + "."));
    body.append(completed);
  } else {
    body.append(element("p", "", milestone.description));
  }
  if (milestone.next) {
    const next = element("p", "next-step");
    next.append(element("strong", "", "Next "), document.createTextNode(milestone.next));
    body.append(next);
  }
  for (const run of milestone.runs || []) body.append(runCard(run));
  card.append(body);
  return card;
}

function experimentCard(experiment) {
  const card = element("details", "card experiment");
  card.id = experiment.id;
  card.open = true;
  const summary = element("summary", "experiment-summary");
  const heading = element("div", "experiment-heading");
  heading.append(element("h3", "", experiment.title));
  const done = experiment.milestones.filter(milestone => milestone.status === "complete").length;
  summary.append(heading, element("span", "badge", `${done}/${experiment.milestones.length} weeks complete`));
  card.append(summary);
  const body = element("div", "experiment-body");
  body.append(element("p", "experiment-description", experiment.description));
  for (const [index, milestone] of experiment.milestones.entries()) body.append(milestoneCard(milestone, index));
  if (experiment.source) body.append(link("Experiment README ↗", experiment.source));
  card.append(body);
  return card;
}

const container = document.getElementById("experiments");
for (const experiment of experiments) container.append(experimentCard(experiment));
