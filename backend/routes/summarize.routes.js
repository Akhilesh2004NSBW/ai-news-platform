const express = require("express");
const summarizeController = require("../controllers/summarize.controller");

const router = express.Router();

router.post("/", summarizeController);

module.exports = router;
