/**
 * Example: Multi-Skill Agent with BAML and Anthropic Skills
 */

import { SkillsClient } from '../skillsWrapper';
import type { SkillConfig } from '../skillsWrapper/types';

async function quarterlyReportAgent() {
  const client = new SkillsClient();

  const skills: SkillConfig[] = [
    { skillType: 'PDF', skillId: 'pdf', version: 'latest' },
    { skillType: 'XLSX', skillId: 'xlsx', version: 'latest' }
  ];

  const prompt = `You are an intelligent agent with access to PDF and Excel skills.

Task: Analyze the Q4 financial report (PDF) and create an Excel summary.

Steps:
1. Read and analyze the Q4 report PDF
2. Extract key financial metrics
3. Create an Excel file with summary and trends

Work systematically and show your reasoning.`;

  console.log('Multi-Skill Agent: Quarterly Report Analysis');
  console.log('Skills Available: PDF, Excel\n');

  try {
    const result = await client.callWithSkills(prompt, skills);
    console.log('\n=== Agent Results ===');
    console.log(result);
  } catch (error) {
    console.error('Error:', error);
  }
}

async function documentComparisonAgent() {
  const client = new SkillsClient();

  const skills: SkillConfig[] = [
    { skillType: 'PDF', skillId: 'pdf', version: 'latest' },
    { skillType: 'DOCX', skillId: 'docx', version: 'latest' },
    { skillType: 'PPTX', skillId: 'pptx', version: 'latest' }
  ];

  const prompt = `Compare these documents and identify:
1. Common themes
2. Discrepancies
3. Unique insights

Documents: Q3_Report.pdf, Strategy_Doc.docx, Executive_Presentation.pptx`;

  console.log('Document Comparison Agent\n');

  try {
    const result = await client.callWithSkills(prompt, skills);
    console.log('\n=== Comparison Results ===');
    console.log(result);
  } catch (error) {
    console.error('Error:', error);
  }
}

if (require.main === module) {
  console.log('BAML-Anthropic Skills: Multi-Skill Agent Examples\n');

  if (!process.env.ANTHROPIC_API_KEY) {
    console.error('Error: ANTHROPIC_API_KEY environment variable not set');
    process.exit(1);
  }

  (async () => {
    await quarterlyReportAgent();
    console.log('\n');
    await documentComparisonAgent();
  })();
}

export { quarterlyReportAgent, documentComparisonAgent };
