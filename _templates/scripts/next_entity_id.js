/**
 * Returns next entity ID (e.g. I042) and increments the vault registry.
 * Used from Templater templates via: <% await tp.user.next_entity_id("idea") %>
 *
 * @param {string} entityType - daily|person|project|place|task|note|idea|meeting
 * @returns {Promise<string>}
 */
async function next_entity_id(entityType) {
  const registryPath = "_meta/entity-registry.json";
  const file = app.vault.getAbstractFileByPath(registryPath);
  if (!file) {
    throw new Error(`Missing ${registryPath}`);
  }
  const raw = await app.vault.read(file);
  const registry = JSON.parse(raw);
  const prefixes = registry.prefixes || {};
  const prefix = prefixes[entityType];
  if (!prefix) {
    throw new Error(`Unknown entity type: ${entityType}`);
  }
  const next = registry.next[entityType] ?? 1;
  const id = `${prefix}${String(next).padStart(3, "0")}`;
  registry.next[entityType] = next + 1;
  await app.vault.modify(file, JSON.stringify(registry, null, 2) + "\n");
  return id;
}

module.exports = next_entity_id;
