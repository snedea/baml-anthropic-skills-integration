/**
 * Example: Data Analysis with BAML and Anthropic Skills
 */

import { SkillsClient } from '../skillsWrapper';

async function analyzeSalesData() {
  const client = new SkillsClient();

  console.log('Analyzing sales data with Agent Skills...');

  try {
    const result = await client.analyzeDataset(
      'sales_data.csv with monthly sales from Jan-Dec 2024',
      'TREND_ANALYSIS',
      ['monthly growth rate', 'seasonal patterns', 'top-performing products']
    );

    console.log('\n=== Analysis Results ===');
    console.log(result);
  } catch (error) {
    console.error('Error:', error);
  }
}

async function analyzeFinancialReport() {
  const client = new SkillsClient();

  console.log('Analyzing financial report...');

  try {
    const result = await client.analyzeDataset(
      'quarterly_financials.xlsx',
      'COMPARATIVE_ANALYSIS',
      ['Q1 vs Q4 revenue', 'profit margin trends', 'expense categories']
    );

    console.log('\n=== Results ===');
    console.log(result);
  } catch (error) {
    console.error('Error:', error);
  }
}

if (require.main === module) {
  console.log('BAML-Anthropic Skills: Data Analysis Example\n');

  if (!process.env.ANTHROPIC_API_KEY) {
    console.error('Error: ANTHROPIC_API_KEY environment variable not set');
    process.exit(1);
  }

  (async () => {
    await analyzeSalesData();
    console.log('\n');
    await analyzeFinancialReport();
  })();
}

export { analyzeSalesData, analyzeFinancialReport };
