import unittest
from config import Settings


def complete_env(**overrides):
    env = {
        'LIVEKIT_URL': 'wss://example.livekit.cloud',
        'LIVEKIT_API_KEY': 'key',
        'LIVEKIT_API_SECRET': 'secret',
        'DEEPGRAM_API_KEY': 'deepgram',
        'CARTESIA_API_KEY': 'cartesia',
    }
    env.update(overrides)
    return env


class SettingsTests(unittest.TestCase):
    def test_missing_credentials_report_names_only(self):
        with self.assertRaisesRegex(ValueError, 'LIVEKIT_URL'):
            Settings.from_env({})

    def test_missing_error_does_not_echo_values(self):
        env = complete_env()
        env['LIVEKIT_API_SECRET'] = ''
        with self.assertRaises(ValueError) as caught:
            Settings.from_env(env)
        self.assertIn('LIVEKIT_API_SECRET', str(caught.exception))
        self.assertNotIn('secret', str(caught.exception))

    def test_routes_mini_through_livekit_without_openai_key(self):
        settings = Settings.from_env(complete_env())
        self.assertEqual(settings.llm_model, 'openai/gpt-4o-mini')

    def test_model_with_slash_is_preserved(self):
        settings = Settings.from_env(complete_env(LLM_MODEL='openai/gpt-4.1-mini'))
        self.assertEqual(settings.llm_model, 'openai/gpt-4.1-mini')

    def test_legacy_openai_model_is_used(self):
        settings = Settings.from_env(complete_env(OPENAI_MODEL='gpt-4.1-mini'))
        self.assertEqual(settings.llm_model, 'openai/gpt-4.1-mini')

    def test_voice_and_agent_defaults(self):
        settings = Settings.from_env(complete_env())
        self.assertEqual(settings.agent_name, 'ai-sdr')
        self.assertEqual(settings.voice_id, 'f786b574-daa5-4673-aa0c-cbe3e8534c02')

    def test_voice_and_agent_overrides(self):
        settings = Settings.from_env(
            complete_env(AGENT_NAME='demo-agent', CARTESIA_VOICE_ID='voice-1')
        )
        self.assertEqual(settings.agent_name, 'demo-agent')
        self.assertEqual(settings.voice_id, 'voice-1')

    def test_rejects_non_websocket_url(self):
        with self.assertRaisesRegex(ValueError, 'wss://'):
            Settings.from_env(complete_env(LIVEKIT_URL='https://example.com'))


if __name__ == '__main__':
    unittest.main()
