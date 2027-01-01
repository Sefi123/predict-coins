import { Stack } from 'expo-router';
import { StatusBar } from 'expo-status-bar';

import { DataProvider } from '@/lib/data';
import { C } from '@/lib/ui';

export default function RootLayout() {
  return (
    <DataProvider>
      <StatusBar style="light" />
      <Stack
        screenOptions={{
          headerStyle: { backgroundColor: C.bottle2 },
          headerShadowVisible: false,
          headerTintColor: C.text,
          contentStyle: { backgroundColor: C.bottle },
        }}>
        <Stack.Screen name="(tabs)" options={{ headerShown: false }} />
        <Stack.Screen name="coin/[symbol]" options={{ title: 'Coin' }} />
      </Stack>
    </DataProvider>
  );
}
