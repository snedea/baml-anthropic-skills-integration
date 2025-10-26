/**
 * Unit tests for SkillsClient
 */

import { SkillsClient } from '../src/skillsWrapper/client';
import type { SkillConfig } from '../src/skillsWrapper/types';

describe('SkillsClient', () => {
  test('initializes with API key', () => {
    const client = new SkillsClient('test_key');
    expect(client).toBeInstanceOf(SkillsClient);
  });

  test('initializes with custom model', () => {
    const client = new SkillsClient('test_key', 'claude-3-5-haiku-20241022');
    expect(client).toBeInstanceOf(SkillsClient);
  });

  test('container cache operations', () => {
    const client = new SkillsClient('test_key');

    expect(client.getContainerId()).toBeUndefined();

    client.clearContainerCache();

    expect(client.getContainerId()).toBeUndefined();
  });

  test('skill config structure', () => {
    const skill: SkillConfig = {
      skillType: 'PDF',
      skillId: 'pdf',
      version: 'latest'
    };

    expect(skill.skillType).toBe('PDF');
    expect(skill.skillId).toBe('pdf');
    expect(skill.version).toBe('latest');
  });

  test('multiple skill configs', () => {
    const skills: SkillConfig[] = [
      { skillType: 'PDF', skillId: 'pdf', version: 'v1.0' },
      { skillType: 'XLSX', skillId: 'xlsx', version: 'latest' }
    ];

    expect(skills).toHaveLength(2);
    expect(skills[0].skillType).toBe('PDF');
    expect(skills[1].skillType).toBe('XLSX');
  });
});

describe('SkillsClient methods', () => {
  test('analyzeDocument method exists', () => {
    const client = new SkillsClient('test_key');
    expect(typeof client.analyzeDocument).toBe('function');
  });

  test('analyzeDataset method exists', () => {
    const client = new SkillsClient('test_key');
    expect(typeof client.analyzeDataset).toBe('function');
  });

  test('streamWithSkills method exists', () => {
    const client = new SkillsClient('test_key');
    expect(typeof client.streamWithSkills).toBe('function');
  });
});
