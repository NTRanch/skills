-- Starter helper fragment (eval fixture)
-- A new Aseprite Lua helper for the mature-variant pipeline.
-- It must satisfy the tiger-style-aseprite Lua script contract before it runs.
local spr = app.activeSprite
if spr == nil then app.alert('no sprite') end
