/**
 * Example: Document Processing with BAML and Anthropic Skills
 */

import { SkillsClient } from '../skillsWrapper';
import type { DocumentQuestion } from '../skillsWrapper/types';

async function analyzeDocumentExample() {
  const client = new SkillsClient();

  const questions: DocumentQuestion[] = [
    { question: 'What is the main topic of this document?' },
    { question: 'What is the total budget mentioned?', context: 'Financial section' },
    { question: 'Who are the key stakeholders?' }
  ];

  console.log('Analyzing document with Agent Skills...');
  console.log(`Questions: ${questions.length}`);

  try {
    const result = await client.analyzeDocument(
      'file_id_or_content',
      questions
    );

    console.log('\n=== Analysis Results ===');
    console.log(result);
  } catch (error) {
    console.error('Error:', error);
  }
}

async function streamingExample() {
  const client = new SkillsClient();

  const skills = [
    { skillType: 'PDF', skillId: 'pdf', version: 'latest' }
  ];

  const prompt = `Analyze the attached document and provide:
1. A comprehensive summary
2. Key findings
3. Important dates and numbers`;

  console.log('Streaming document analysis...');

  try {
    for await (const update of client.streamWithSkills(prompt, skills)) {
      if (update.type === 'content') {
        process.stdout.write(update.content || '');
      } else if (update.type === 'pause') {
        console.log(`\n[Paused - Container ID: ${update.containerId}]`);
      } else if (update.type === 'complete') {
        console.log('\n[Complete]');
      } else if (update.type === 'error') {
        console.log(`\n[Error: ${update.error}]`);
      }
    }
  } catch (error) {
    console.error('Error:', error);
  }
}

// Main execution
if (require.main === module) {
  console.log('BAML-Anthropic Skills: Document Processing Example\n');

  if (!process.env.ANTHROPIC_API_KEY) {
    console.error('Error: ANTHROPIC_API_KEY environment variable not set');
    process.exit(1);
  }

  (async () => {
    await analyzeDocumentExample();
    console.log('\n');
    await streamingExample();
  })();
}

export { analyzeDocumentExample, streamingExample };
