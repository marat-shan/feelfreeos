/**
 * Ensure that the attachments folder for an entity exists.
 *
 * Creates intermediate directories as needed:
 *   _attachments/
 *   _attachments/{group}/
 *   _attachments/{group}/{id-lowercase}/
 *
 * Used from Templater templates via:
 *   <% await tp.user.ensure_attachments_folder("projects", "A001") %>
 *
 * @param {string} group - bucket name (e.g. "projects", "ideas")
 * @param {string} id    - entity ID (e.g. "A001"); will be lowercased
 * @returns {Promise<string>} relative folder path
 */
async function ensure_attachments_folder(group, id) {
  if (!group || !id) {
    throw new Error("ensure_attachments_folder: group and id required");
  }
  const safeGroup = String(group).toLowerCase().trim();
  const safeId = String(id).toLowerCase().trim();
  const folder = `_attachments/${safeGroup}/${safeId}`;

  const adapter = app.vault.adapter;
  const segments = folder.split("/");
  let current = "";
  for (const part of segments) {
    current = current ? `${current}/${part}` : part;
    if (!(await adapter.exists(current))) {
      await app.vault.createFolder(current);
    }
  }
  return folder;
}

module.exports = ensure_attachments_folder;
